import os

divided_by = 10

crystal_folder_location = '_white_imgc.win32.bin/db/crystal'
if not os.path.exists(crystal_folder_location):
    exit(1)

for file in os.listdir(crystal_folder_location):
    file = os.path.join(crystal_folder_location, file)
    with open(file, 'rb') as f:
        content = bytearray(f.read())
    end_at = int.from_bytes(content[0x20:0x24], byteorder='big')
    index = 0x90
    
    while index < end_at:
        offset = int.from_bytes(content[index + 16 : index + 20], byteorder='big')
        cost = int.from_bytes(content[offset + 0 : offset + 4], byteorder='big')
        if cost > 0:
            content[offset + 0 : offset + 4] = (1).to_bytes(4, byteorder='big')
        index += 0x20

    with open(file, 'wb') as f:
        f.write(content)
