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

* the above two lines are the header and the last one is the the ascii value for the character apearing in the text(which in this case if A which is equal to 65) and the respective frequency which in this case is 24.

* From the out put, we can conclude that the file is compressed successfully and there is a positive space saved which can even ensure that.

* for 1000 repeated characters of (A)
* output: 
original size before compression= 1000
size after compressed = 15
space saved: 98.5

HUF1
1
65 1000


* if it were AAAAAAAAAAAAAAAAAAAAAAAAaaaaaaaaa
* output: 
HUF1
2
65 24
97 9
���

* same working pirnciple and output standard (character with ascii 65(A) written 24 times and character with ascii 97(a) written 9 times) as the first one but here there is ��� at the last line because there occur 1s and 0s in the tree since there are differnt nodes with different frequencies and values and since it doesnt put them as plain text but binary bytes which are not valid python characters it prints that line at last.

* "ABCD"
* output: 
original size before compression= 4
size after compressed = 25
space saved: -525.0

HUF1
4
65 1
66 1
67 1
68 1

* for Binary data
* output: 
original size before compression = 256
Size after compressed = 1858
space saved: -625.78125

HUF1
256
0 1
1 1
2 1
...
254 1
255 1

* file containing "BANANA"
* output: 
original size before compression= 6
size after compressed = 24
space saved: -300.0

HUF1
3
65 3
66 1
78 2
* The file is compressed from 6 bytes to 2 bytes, but there exists a 22 byte header since there are 3 distinct characters in it and it makes the file after sompression 24 and space saved negative

* repeatitive text(BANANA written 1000 times)
* output:
original size before compression = 6000
Size after compressed = 1152
space saved: 80.8

HUF1
3
65 3000
66 1000
78 2000

* ** as seen in the above two trees, "BANANA" and repeatitive text with "BANANA" written 1000 times, There is a significant change in the size saved and size after and before compression. At the first one with only one "BANANA" file, the compression can not be seen clearly since there occur 18 more bytes after compression. At the second case with "BANANA" written 1000 times the compression can be detected with just looking at the respective sizes before and after compression.

* ** Why this occurs?
* This occurs because of the 22 byte fixed header and 27(because of the frequencies multiple digits) byte fixed header created in first and second case respenctively. As shown in the outputs from the temporary test file called notes.huff, the headers for both of them is the same since there are the same number of distinct number of characters. But, the one with only one "BANANA" text makes the byte from the header have significant change on the file size. From the output, the size is 24 after compression, with the header having 22 bytes, we can know that the file's actual size is compressed to 24-22 = 2, but the 22 bytes have significant change making it look like it didn't compressed yet. The second case with "BANANA" written 1000 times is known to be compressed just by looking at the size. Because, since the size of the original one is already large the 22 byte added form the header wouldn have almost no effect. Therefore, 1152-27= 1125 is the actual size of the 1000 times written "BANANA" text after compression. Here we can see that the 22 byte wouldn't have that much value. This can also be shown in the size saved as :

*The size saved is negative at the first one("BANANA" written once) and the size saved for the second one ("BANANA" written 1000 times) for the reason of the header size.

* ** Damaged signature
* HUF1 to HUF2
Error: Invalid signature, Expected 'HUF1' got b'HUF2'

HUF2
3
65 3
66 1
78 2
<2 binary payload bytes: 0x9B 0x00>

* missing table line(\n)
Error: incorrect header, data end before new line feed

HUF1
3
65 3
66 1
<2 binary payload bytes: 0x9B 0x00>

* final byte removed from BANANA
Error: only 5 bytes decoded while 6 bytes expected

HUF1
3
65 3
66 1
78 2
<1 binary payload byte: 0x9B>


# Compression test result table
| # | Test Case | Input Data | Original Size | Header Size | Payload Size | Total Archive Size | Space Saved |
| :-: | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Empty file | b"" (0 bytes) | 0 B | 7 B | 0 B | 7 B | N/A |
| 2 | Single repeated byte | "AAAA" (4 bytes) | 4 B | 11 B | 0 B | 11 B | -175.00% |
| 3 | Repeated text (24 B) | "A" × 24 | 24 B | 13 B | 0 B | 13 B | 45.83% |
| 4 | Repeated text (1,000 B) | "A" × 1,000 | 1,000 B | 15 B | 0 B | 15 B | 98.50% |
| 5 | Worked example | "BANANA" (6 bytes) | 6 B | 22 B | 2 B | 24 B | -300.00% |
| 6 | Repetitive text | "BANANA" × 1,000 | 6,000 B | 27 B | 1,125 B | 1,152 B | 80.80% |
| 7 | Tie-breaking | "ABCD" (4 bytes) | 4 B | 24 B | 1 B | 25 B | -525.00% |
| 8 | Binary data (`0..255`) | Bytes 0 through 255 once each | 256 B | 1,602 B | 256 B | 1,858 B | -625.78% |


# This is the test cases result table for decompression functions
| # | Test Case | Input Archive (.huf) | Expected Behavior | Restored Size | Exit Code | Output File Kept? | Actual Result / Terminal Output |
| :-: | :--- | :--- | :--- | :---: | :---: | :---: | :--- |
| 1 | Empty file | 7 B (HUF1\n0\n) | Restore empty file | 0 B | 0 | Yes | Exact byte-for-byte match (0 B) |
| 2 | Single repeated byte | 11 B (HUF1\n1\n65 4\n) | Repeat byte 65 4 times | 4 B | 0 | Yes | Exact match ("AAAA", 4 B) |
| 3 | Repeated text (1,000 B) | 15 B (HUF1\n1\n65 1000\n) | Repeat byte 65 1,000 times | 1,000 B | 0 | Yes | Exact match ("A" × 1,000, 1,000 B) |
| 4 | Worked example | 24 B ("BANANA" archive) | Rebuild tree & decode 6 bytes | 6 B | 0 | Yes | Exact match ("BANANA", 6 B) |
| 5 | Repetitive text | 1,152 B ("BANANA" × 1,000) | Rebuild tree & decode 6,000 bytes | 6,000 B | 0 | Yes | Exact match ("BANANA" × 1,000, 6,000 B) |
| 6 | Tie-breaking | 25 B ("ABCD" archive) | Deterministic tie-break recovery | 4 B | 0 | Yes | Exact match ("ABCD", 4 B) |
| 7 | Binary data (`0..255`) | 1,858 B (all 256 byte values) | Preserve all bytes (`0x00`–`0xFF`) | 256 B | 0 | Yes | Exact byte-for-byte match (256 B) |
| 8a | Damaged signature | 24 B (HUF2\n...) | Reject invalid header signature | — | 1 | No | error: Invalid signature, Expected 'HUF1' got b'HUF2' |
| 8b | Missing table line | 19 B (k=3, only 2 rows) | Reject incomplete frequency table | — | 1 | No | error: incorrect header, data end before new line feed |
| 8c | Truncated payload | 23 B (final \x00 removed) | Reject incomplete bit stream | — | 1 | No | error: only 5 bytes decoded while 6 bytes expected |
| 9 | Missing input file | Non-existent .huf path | Report file read error cleanly | — | 1 | No | error: can not read '<file>', [Errno 2] No such file or directory |


