import hashlib
import os

# Function to generate hash
def hashFile(filename):
    BLOCKSIZE = 65536
    hasher = hashlib.md5()

    with open(filename, 'rb') as file:
        buf = file.read(BLOCKSIZE)
        while buf:
            hasher.update(buf)
            buf = file.read(BLOCKSIZE)

    return hasher.hexdigest()


if __name__ == "__main__":
    # Take folder path from user
    folder_path = input("Enter folder path: ").strip()

    # Check if valid
    if not os.path.exists(folder_path):
        print("Invalid path!")
        exit()

    if not os.path.isdir(folder_path):
        print("Not a folder!")
        exit()

    hashMap = {}
    deletedFiles = []

    # Get files from that folder
    filelist = [
        os.path.join(folder_path, f)
        for f in os.listdir(folder_path)
        if os.path.isfile(os.path.join(folder_path, f))
    ]

    # Check duplicates
    for f in filelist:
        key = hashFile(f)

        if key in hashMap:
            deletedFiles.append(f)
            os.remove(f)   # ⚠️ permanently deletes
        else:
            hashMap[key] = f

    # Output
    if deletedFiles:
        print("\nDeleted Files:")
        for file in deletedFiles:
            print(file)
    else:
        print("\nNo duplicate files found")