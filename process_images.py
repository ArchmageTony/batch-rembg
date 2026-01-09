import argparse
import os
from pathlib import Path
from rembg import remove, new_session
import sys

def process_images(model_name):
    input_dir = Path("input")
    output_dir = Path("output")
    
    if not input_dir.exists():
        print(f"Error: Input directory '{input_dir}' does not exist.")
        return

    output_dir.mkdir(exist_ok=True)

    print(f"Initializing session with model: {model_name}...")
    try:
        session = new_session(model_name)
    except Exception as e:
        print(f"Error creating session: {e}")
        return

    # Supported extensions
    extensions = ['*.png', '*.jpg', '*.jpeg', '*.bmp', '*.webp']
    files = []
    for ext in extensions:
        files.extend(input_dir.glob(ext))
        files.extend(input_dir.glob(ext.upper()))

    # Remove duplicates
    files = sorted(list(set(files)))

    if not files:
        print("No images found in input directory.")
        return

    print(f"Found {len(files)} images. Starting processing...")

    for i, file_path in enumerate(files):
        try:
            print(f"[{i+1}/{len(files)}] Processing: {file_path.name}")
            
            # Read input image as bytes
            with open(file_path, 'rb') as f:
                input_data = f.read()
            
            # Remove background
            output_data = remove(input_data, session=session)
            
            # Save output image (force png for transparency)
            output_filename = file_path.stem + ".png"
            output_path = output_dir / output_filename
            
            with open(output_path, 'wb') as f:
                f.write(output_data)
                
        except Exception as e:
            print(f"Failed to process {file_path.name}: {e}")

    print("Batch processing complete.")

def interactive_select_model():
    print("请选择要使用的去背景模型:")
    print("1. u2net (默认，通用模型)")
    print("2. u2netp (u2net 的轻量级版本)")
    print("3. u2net_human_seg (人像分割)")
    print("4. u2net_cloth_seg (衣物分割)")
    print("5. silueta (极小模型，适用于人像/肖像)")
    print("6. isnet-general-use (通用模型，另一种选择)")
    print("7. isnet-anime (动漫角色分割)")
    print("8. sam (Segment Anything Model，万物分割模型)")
    print("9. birefnet-general (通用)")
    print("10. birefnet-general-lite (轻量级通用)")
    print("11. birefnet-portrait (人像/肖像)")
    print("12. birefnet-dis (二分图像分割)")
    print("13. birefnet-hrsod (高分辨率显著目标检测)")
    print("14. birefnet-cod (伪装目标检测)")
    print("15. birefnet-massive (大规模通用)")
    print("16. bria-rmbg (BRIA AI 最先进的背景去除模型)")

    choice = input("请输入选项数字 (默认为 1): ").strip()
    
    models = {
        "1": "u2net",
        "2": "u2netp",
        "3": "u2net_human_seg",
        "4": "u2net_cloth_seg",
        "5": "silueta",
        "6": "isnet-general-use",
        "7": "isnet-anime",
        "8": "sam",
        "9": "birefnet-general",
        "10": "birefnet-general-lite",
        "11": "birefnet-portrait",
        "12": "birefnet-dis",
        "13": "birefnet-hrsod",
        "14": "birefnet-cod",
        "15": "birefnet-massive",
        "16": "bria-rmbg"
    }
    
    return models.get(choice, "u2net")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Batch remove background from images using rembg.')
    parser.add_argument('--model', type=str, default='u2net', help='Model name to use')
    parser.add_argument('--interactive', action='store_true', help='Use interactive menu to select model')
    args = parser.parse_args()
    
    if args.interactive:
        model = interactive_select_model()
        print(f"\n已选择模型: {model}\n")
        process_images(model)
    else:
        process_images(args.model)
