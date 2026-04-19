## Duplicate Files Remover  

This is a simple Python script that helps you find and remove duplicate files from a folder. It works by comparing the actual content of files instead of just their names.  

## Features  
Detects duplicate files based on file content  
Uses MD5 hashing for accurate comparison  
Automatically removes duplicate files  
Fast and lightweight (no external libraries needed)  

## Prerequisites  
Python should be installed on your system  
Uses built-in modules:  
os  
hashlib  

## How to Run  

Run the script using the following command:  

python3 duplicatefileremover.py  

Make sure you run it inside the folder you want to check.  

## Sample Output  

Add your screenshot here to show how the output looks.  

## How It Works  

The script scans all the files in the folder.  
It generates an MD5 hash value for each file.  
If two files have the same hash value, they are considered duplicates.  
The script keeps one file and deletes the duplicate copies.  

## Important Note  

Duplicate files are permanently deleted from your system.  
It is recommended to test the script on sample files before using it on important data.  

 
## Jaisree  
Author 
