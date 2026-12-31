# File_compression functions test cases
* ** Empty File
* created an empty file and tested the functions manually with 
if __name__ == "__main__":
    compress_file("notes.txt", "notes.huf")
where notes.txt is the empty file created and notes.huff where the results form the test case returned
* the out put was like: 
original size before compression= 0
size after compressed = 7
space saved: N/A

* since the original_size=0 (empty file), there would be no space saved(N/A), size after compression is 7 because the header would be generated any way and it would be like ( HUF1\n0\n) or 
HUF1
0 
in the notes.huff file