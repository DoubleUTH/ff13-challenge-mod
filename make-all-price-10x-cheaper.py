import os

divided_by = 10

item_file_location = '_white_imgc.win32.bin/db/resident/item.wdb'
shop_file_location = '_white_imgc.win32.bin/db/resident/shop.wdb'
if not os.path.exists(item_file_location) or not os.path.exists(shop_file_location):
    exit(1)

with open(item_file_location, 'rb') as f:
    content = bytearray(f.read())

with open(shop_file_location, 'rb') as f:
    shop = bytearray(f.read())

end_at = int.from_bytes(content[0x20:0x24], byteorder='big')

index = 0x90
while index < end_at:
    name = content[index:index + 16].strip(b'\0') + b'\0'
    if not name.startswith(b'key_') and (name.startswith(b'acc_') or name.startswith(b'wea_') or name in shop):
        offset = int.from_bytes(content[index + 16 : index + 20], byteorder='big')
        buy_price = max(1, int.from_bytes(content[offset + 12 : offset + 16], byteorder='big') // divided_by)
        sell_price = max(1, int.from_bytes(content[offset + 16 : offset + 20], byteorder='big') // divided_by)
        print(name, buy_price, sell_price)
        content[offset + 12 : offset + 16] = buy_price.to_bytes(4, byteorder='big')
        content[offset + 16 : offset + 20] = sell_price.to_bytes(4, byteorder='big')
    index += 0x20

with open(item_file_location, 'wb') as f:
    f.write(content)
