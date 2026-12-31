# File_compression functions test cases

* ** Empty File
* created an empty file and tested the functions manually with 
if __name__ == "__main__":
    compress_file("notes.txt", "notes.huf")
where notes.txt is the empty file created and notes.huff where the results form the test case returned

* run the program in the terminal using python huffman_compression_decompression.py

* the out put was like: 
original size before compression= 0
size after compressed = 7
space saved: N/A

* since the original_size=0 (empty file), there would be no space saved(N/A), size after compression is 7 because the header would be generated any way and it would be like ( HUF1\n0\n) or 
HUF1
0 
in the notes.huff file

* ** file with repeated characters(AAAAAAAAAAAAAAAAAAAAAAAA)
* created a file containning reapeating characters as the above one, and run the python file with the same command stated at the last tst case
* out put was:
original size before compression= 24
size after compressed = 13
space saved: 45.833333333333336

HUF1
1
65 24

* the above two lines are the header and the last one is the bits created and packed and expressed in hexadecimal notation(with meaning = a character with ascii value 65(A) written 24 times)

*From the out put, we can conclude that the file is compressed successfully and there is a positive space saved which can even ensure that.

* if it were 
* output: 
HUF1
2
65 24
97 9
���

* same working pirnciple and output standard (character with ascii 65(A) written 24 times and character with ascii 97(a) written 9 times) as the first one but here there is ��� at the last line because there occur 1s and 0s in the tree since there are differnt nodes with different frequencies and values and since it doesnt put them as plain text but binary bytes which are not valid python characters it prints that line at last.
