import argparse
import sys
from typing import Tuple, Optional
from PIL import Image, ImageDraw, ImageFilter

def create_mac_terminal(
    input_image_path: str,
    output_image_path: str,
    title_bar_height: int = 35,
    padding: int = 0,
    bg_color: Tuple[int, int, int] = (25, 25, 25),
    shadow_blur: int = 20,
    shadow_offset: int = 10,
    corner_radius: int = 10
) -> None:
    """
    Wraps a terminal screenshot in a Mac-style window with a shadow.

    Args:
        input_image_path: Path to the source image.
        output_image_path: Path to save the generated image.
        title_bar_height: Height of the window title bar.
        padding: Padding around the screenshot inside the window.
        bg_color: RGB tuple for the window background color.
        shadow_blur: Radius of the shadow blur.
        shadow_offset: Offset of the shadow.
        corner_radius: Radius of the window corners.
    """

    # --- Configuration ---
    button_radius = 6
    button_spacing = 20
    button_margin = 15
    
    # --- Load Input Image ---
    try:
        terminal_screen = Image.open(input_image_path).convert("RGBA")
    except FileNotFoundError:
        print(f"Error: Input image '{input_image_path}' not found.")
        sys.exit(1)
    except Exception as e:
        print(f"Error opening image: {e}")
        sys.exit(1)

    # --- Create the Window ---
    # Window dimensions include padding
    window_width = terminal_screen.width + (padding * 2)
    window_height = terminal_screen.height + title_bar_height + padding
    
    # Create the window background
    # Ensure bg_color has 4 components if passed as RGB, or use as is if RGBA (though type hint is RGB)
    # We'll stick to RGB input and add full opacity
    window_bg = bg_color + (255,)
    window = Image.new("RGBA", (window_width, window_height), window_bg)
    draw = ImageDraw.Draw(window)

    # --- Draw Title Bar Buttons ---
    colors = [(237, 106, 94), (245, 189, 79), (97, 196, 84)]  # Red, Yellow, Green
    for i, color in enumerate(colors):
        x = button_margin + (i * button_spacing)
        y = (title_bar_height - (button_radius * 2)) // 2
        draw.ellipse(
            (x, y, x + button_radius * 2, y + button_radius * 2),
            fill=color,
            outline=color
        )

    # --- Paste the Terminal Screen ---
    # Paste at (padding, title_bar_height)
    window.paste(terminal_screen, (padding, title_bar_height), terminal_screen if terminal_screen.mode == 'RGBA' else None)

    # --- Create Rounded Corners (using a mask) ---
    mask = Image.new("L", window.size, 0)
    mask_draw = ImageDraw.Draw(mask)
    mask_draw.rounded_rectangle(
        (0, 0, window_width, window_height),
        radius=corner_radius,
        fill=255
    )
    
    # Apply the mask to the window
    # Note: This replaces the window's alpha channel with the mask.
    # Areas outside the rounded rectangle become transparent.
    window.putalpha(mask)

    # --- Create the Shadow ---
    # Create a larger canvas for the final image with shadow
    final_width = window_width + shadow_blur * 2 + shadow_offset
    final_height = window_height + shadow_blur * 2 + shadow_offset
    final_image = Image.new("RGBA", (final_width, final_height), (0, 0, 0, 0))
    
    # Create the shadow layer
    shadow = Image.new("RGBA", (window_width, window_height), (0, 0, 0, 255))
    # Apply rounded corners to the shadow as well, but darker/more transparent
    shadow.putalpha(mask.point(lambda p: p * 0.3)) # Make shadow semi-transparent
    
    # Blur the shadow
    shadow_blurred = shadow.filter(ImageFilter.GaussianBlur(shadow_blur))
    
    # Paste the shadow onto the final image, offset to bottom-right
    final_image.paste(shadow_blurred, (shadow_blur + shadow_offset, shadow_blur + shadow_offset), shadow_blurred)
    
    # --- Compose Final Image ---
    # Paste the window onto the final image
    final_image.paste(window, (shadow_blur, shadow_blur), window)

    # --- Save the Result ---
    final_image.save(output_image_path)
    print(f"Mac-style terminal image saved to {output_image_path}")


def parse_color(color_str: str) -> Tuple[int, int, int]:
    """Parses a comma-separated RGB string into a tuple."""
    try:
        parts = [int(x.strip()) for x in color_str.split(',')]
        if len(parts) != 3:
            raise ValueError
        return tuple(parts)
    except ValueError:
        raise argparse.ArgumentTypeError("Color must be logical RGB values separated by commas, e.g., '25,25,25'")


import os

# ... (Previous imports and functions: create_mac_terminal, parse_color)

def main():
    parser = argparse.ArgumentParser(description="Wrap a terminal screenshot in a Mac-style window.")
    parser.add_argument("input_files", nargs='*', help="Path(s) to the input screenshot file(s).")
    parser.add_argument("-o", "--output", help="Specific output filename (only valid for single input file).")
    parser.add_argument("--output-dir", help="Directory to save output files (default: same as input).")
    parser.add_argument("--suffix", default="_mac", help="Suffix to append to output filename (default: _mac).")
    
    # ... (Other arguments: padding, bg-color, etc.)
    parser.add_argument("--padding", type=int, default=0, help="Padding around the screenshot inside the window (default: 0).")
    parser.add_argument("--bg-color", type=parse_color, default="25,25,25", help="Window background color as R,G,B (default: 25,25,25).")
    parser.add_argument("--title-bar-height", type=int, default=35, help="Height of the title bar (default: 35).")
    parser.add_argument("--shadow-blur", type=int, default=20, help="Shadow blur radius (default: 20).")
    parser.add_argument("--shadow-offset", type=int, default=10, help="Shadow offset (default: 10).")
    parser.add_argument("--corner-radius", type=int, default=10, help="Window corner radius (default: 10).")
    parser.add_argument("--create-demo", action="store_true", help="Generate a dummy screenshot for testing.")

    args = parser.parse_args()

    if args.create_demo:
        print("Generating dummy screenshot...")
        dummy_img = Image.new('RGB', (600, 300), color=(10, 10, 10))
        d = ImageDraw.Draw(dummy_img)
        d.text((10,10), "PID  USER  TIME COMMAND\n1    root  0:00 nginx: master process...", fill=(255,255,255))
        dummy_img.save('dummy_screenshot.png')
        print("Created 'dummy_screenshot.png'. Use it as input.")
        return

    if not args.input_files:
        parser.error("the following arguments are required: input_files")

    # If multiple files are provided, --output cannot be used
    if len(args.input_files) > 1 and args.output:
        parser.error("--output can only be used with a single input file. Use --output-dir instead.")

    # Create output directory if it doesn't exist
    if args.output_dir and not os.path.exists(args.output_dir):
        os.makedirs(args.output_dir)

    for input_file in args.input_files:
        # Determine output path
        if len(args.input_files) == 1 and args.output:
            output_path = args.output
        else:
            # Generate output filename based on input filename
            filename = os.path.basename(input_file)
            name, ext = os.path.splitext(filename)
            output_filename = f"{name}{args.suffix}{ext}"
            
            if args.output_dir:
                output_path = os.path.join(args.output_dir, output_filename)
            else:
                # Save in the same directory as input
                output_path = os.path.join(os.path.dirname(input_file), output_filename)

        print(f"Processing '{input_file}' -> '{output_path}'...")
        create_mac_terminal(
            input_image_path=input_file,
            output_image_path=output_path,
            title_bar_height=args.title_bar_height,
            padding=args.padding,
            bg_color=args.bg_color,
            shadow_blur=args.shadow_blur,
            shadow_offset=args.shadow_offset,
            corner_radius=args.corner_radius
        )

if __name__ == "__main__":
    main()