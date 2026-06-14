import torch
import joblib

import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), "InstantDrag"))

from safetensors.torch import load_file
from flowgen.models import UnetGenerator
from flowdiffusion.pipeline import FlowDiffusionPipeline

def load_models():
    device = "cuda" if torch.cuda.is_available() else "cpu"
    flowgen = None
    pipe = None
    
    # 1. Load FlowGen (Math for the drag)
    flowgen = UnetGenerator(input_nc=5, output_nc=2)
    state_dict = load_file("weights/flowgen_config2.safetensors")
    flowgen.load_state_dict(state_dict)
    flowgen = flowgen.to(device)
    flowgen.eval()

    
    # 2. Load FlowDiffusion (The painting engine)
    pipe = FlowDiffusionPipeline.from_pretrained(
        "weights/flowdiffusion",
        torch_dtype=torch.float16
    ).to(device)

    # pipe.vae.to(dtype=torch.float32) 
    
    # pipe.safety_checker = None
    # if device == "cuda":
    #     pipe.enable_attention_slicing()

    m= [flowgen, pipe ]
    joblib.dump(m, './model.pkl')


if __name__ == "__main__":
    load_models()