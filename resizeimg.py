import os
from PIL import Image, ImageOps

def  process_img():
    
    #Check position within the file explorer
    current_dir = os.path.dirname(os.path.abspath(__file__))
    
    subfolder_name = "Modified Images"
    exit_route = os.path.join(current_dir, subfolder_name)

    #Create a folder to house the resized images
    if not os.path.exists(exit_route):
        print(f"Atenttion, no 'Modified Images' folder. A folder for modified images will be created and named: {subfolder_name}")
        input("Press Enter to continue")
        os.makedirs(exit_route)

    valid_extensions = ('.png', '.jpg', '.jpeg', '.bmp', '.webp', '.tiff')

    counter = 0
    
    print("Resizing...\n")


    for file_name in os.listdir(current_dir):
        if file_name.lower().endswith(valid_extensions):
            image_route = os.path.join(current_dir, file_name)

            try:
                with Image.open(image_route) as img:
                    img = ImageOps.exif_transpose(img)
                    original_width, original_height = img.size

                    #Check if image has a side smaller than 950px, ignores if that's the case
                    if original_width >= 950 and original_height >= 950:

                        #If horizontal, change height to 950px
                        if original_width >= original_height:
                            new_height = 950

                            #Mantener proporciones
                            proportional = new_height / float(original_height)
                            new_width = int(float(original_width) * proportional)
                            img_type = "Horizontal"
                        else:

                        #If vertical, change width to 950px
                            new_width = 950

                            proportional = new_width / float(original_width)
                            new_height = int(float(original_height) * proportional)
                            img_type = "Vertical"
                        
                        #Apply size changes
                        resized_img = img.resize((new_width, new_height), Image.Resampling.LANCZOS)

                        #Compress and save to subfolder
                        save_route = os.path.join(exit_route, file_name)
                        resized_img.save(
                                         save_route, 
                                         quality=78, 
                                         optimize=True, 
                                         exif=b"", 
                                         dpi=(72, 72)
                                        )

                        counter += 1
                        print (f"[{img_type}] {file_name} -> New size : {new_width}x{new_height}px")
                    else:
                        print(f"[Skipped] {file_name} has a side with less or equal to 950px ({original_width}x{original_height}px)")

            except Exception as error:
                print(f"Error at modifying '{file_name}': {error}")
    
    print(f"Succesfully processed {counter} image(s).")
    input("Press enter to close")

if __name__ =="__main__":
    process_img()
