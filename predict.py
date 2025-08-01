import torch
from molscribe import MolScribe
import warnings
warnings.filterwarnings('ignore')

if __name__ == "__main__":
    img_path = "imatinib.jpg"
    device = torch.device('cpu')
    model = MolScribe(device)
    output = model.predict_image_file(img_path)


    print(output['smiles'])
