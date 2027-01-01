from io import BytesIO

import numpy as np
import onnx
import onnxruntime as ort
import torch


def calibrate(values):
    # 两个温度探头按相同系数换算，示范固定形状的无状态图
    class Celsius(torch.nn.Module):
        def forward(self, x):
            return (x - 32) / 1.8

    torch.manual_seed(42)
    model = Celsius().eval()
    buffer = BytesIO()
    torch.onnx.export(model, torch.zeros(1, 2), buffer,
                      input_names=["fahrenheit"], opset_version=17)
    graph = buffer.getvalue()
    onnx.checker.check_model(onnx.load_from_string(graph))
    session = ort.InferenceSession(graph, providers=["CPUExecutionProvider"])
    inputs = np.asarray(values, dtype=np.float32)
    result = session.run(None, {"fahrenheit": inputs})[0]
    # 同一输入在两个后端执行，避免把单位差异误判成导出误差
    with torch.inference_mode():
        reference = model(torch.from_numpy(inputs)).numpy()
    np.testing.assert_allclose(result, reference, rtol=1e-5, atol=1e-6)
    return result


if __name__ == "__main__":
    print(calibrate([[32, 212]]))
