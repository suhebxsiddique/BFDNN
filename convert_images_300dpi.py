"""
Convert existing PNG images to 300 DPI high-resolution versions for publication
"""

from PIL import Image
import os
from pathlib import Path

def convert_to_300dpi(input_path, output_path=None):
    """
    Convert PNG image to 300 DPI version
    
    Args:
        input_path: Path to input PNG file
        output_path: Path to save 300 DPI version (default: input_path with _300dpi suffix)
    """
    try:
        # Open image
        img = Image.open(input_path)
        
        # Get current DPI (default to 72 if not set)
        current_dpi = img.info.get('dpi', (72, 72))
        
        # Calculate scaling factor
        scale_factor = 300 / current_dpi[0] if current_dpi[0] > 0 else 300 / 72
        
        # Calculate new dimensions
        new_width = int(img.width * scale_factor)
        new_height = int(img.height * scale_factor)
        
        # Resize using high-quality resampling
        resized_img = img.resize((new_width, new_height), Image.Resampling.LANCZOS)
        
        # Set DPI to 300
        if output_path is None:
            base, ext = os.path.splitext(input_path)
            output_path = f"{base}_300dpi{ext}"
        
        # Save with 300 DPI
        resized_img.save(output_path, dpi=(300, 300), quality=95)
        
        print(f"✓ Converted: {os.path.basename(input_path)}")
        print(f"  Original: {img.width}x{img.height} @ {current_dpi[0]} DPI")
        print(f"  New: {new_width}x{new_height} @ 300 DPI")
        print(f"  Saved to: {output_path}\n")
        
        return output_path
    
    except Exception as e:
        print(f"✗ Error converting {input_path}: {e}\n")
        return None


def main():
    """Convert all PNG images in experimental_results to 300 DPI"""
    
    exp_dir = Path("experimental_results")
    if not exp_dir.exists():
        print("Error: experimental_results folder not found!")
        return
    
    # Images to convert (most important for research paper)
    priority_images = [
        "bfdnn_flow_diagram.png",
        "graph1_algorithm_comparison.png",
        "graph3_convergence_analysis.png",
        "graph2_hyperparameter_analysis.png",
        "graph4_confusion_matrix.png"
    ]
    
    print("=" * 70)
    print("Converting PNG Images to 300 DPI for Publication")
    print("=" * 70 + "\n")
    
    converted_files = []
    
    for img_file in priority_images:
        input_path = exp_dir / img_file
        if input_path.exists():
            # Save with _300dpi suffix in same directory
            output_path = exp_dir / img_file.replace(".png", "_300dpi.png")
            result = convert_to_300dpi(str(input_path), str(output_path))
            if result:
                converted_files.append((img_file, output_path))
    
    print("=" * 70)
    print(f"Conversion Complete! ({len(converted_files)} files)")
    print("=" * 70 + "\n")
    
    print("High-Resolution 300 DPI Files Ready:")
    for original, converted in converted_files:
        print(f"  • {converted.name}")
    
    print("\nThese high-resolution images are suitable for:")
    print("  • Journal/Conference submissions")
    print("  • Print publications")
    print("  • High-quality presentations")


if __name__ == "__main__":
    main()
