# simplify_yolov5.py

import onnxruntime
import numpy as np
import onnx_graphsurgeon as gs
import onnx
from onnxsim import simplify
import onnx.helper as helper

onnx_model = onnx.load("/home/ubuntu/liuting/data/Detection/person/output/quarter_view/exp67/weights/best.onnx")
shape_dict = {"images":(4,3,640,640)}

#图优化
onnx_model, check = simplify(onnx_model, dynamic_input_shape=False,overwrite_input_shapes=shape_dict)

graph = gs.import_onnx(onnx_model)
target_model = '/home/ubuntu/liuting/data/Detection/person/output/quarter_view/exp67/weights/best_backbone.onnx'

#修改输入、输出
graph.inputs = [graph.tensors()["images"].to_variable(dtype=np.float32, shape=shape_dict['images'])]
graph.outputs = [graph.tensors()["/model.24/Sigmoid_output_0"].to_variable(dtype=np.float32),
                 graph.tensors()["/model.24/Sigmoid_1_output_0"].to_variable(dtype=np.float32),
                 graph.tensors()["/model.24/Sigmoid_2_output_0"].to_variable(dtype=np.float32)]

#裁剪无用的node
graph.cleanup().toposort()

opset = [
    helper.make_operatorsetid("ai.onnx", 12)
]

#修改opset_version
onnx_model=gs.export_onnx(graph,opset_imports=opset,producer_name="pytorch", producer_version="2.4")    
onnx.save(onnx_model, target_model)

#让Netron显示形状
#onnx.save(onnx.shape_inference.infer_shapes(onnx.load(target_model)), target_model)

#onnxruntime推理测试
input_fp32=np.zeros((4,3,640,640),dtype=np.float32)
ort_session = onnxruntime.InferenceSession(target_model)
ort_inputs = {ort_session.get_inputs()[0].name: input_fp32}
ort_outs = ort_session.run(None, ort_inputs)
for i in ort_outs:
    print(i.shape)
