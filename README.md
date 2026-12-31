# Huffman file compressor decompressor
* Readme.md: project structure, requirements, how to run?, Group members with respective contributions 
* a file compressor a compressor which works with a tree structure created based on the values, the positions and the frequencies of the characters or the contents in the file needed to be compressed using a binary huffman tree designed based on byte_frequencies and values
# Project Structure
- huffman_compression_decompression.py: is the main file of our project to perform compression and decompression on the files provided by the user 
- test.py: a file that automatically checks if the program functions properly under different cases such as an empty file and files containing different data. It also verifies that the original and restored files are exactly the same.
- report.md: is proof and explanation of the academic work we put in while building this project.
- README.md
# Requirements 
The project requires Python three to be installed on the computer and doesn't need external libraries since we already used built in file functions such as heapq,os, and sys.
# How to run?
* If the compression function is the only one to be checked, create a file called notes.txt with the specified case wanted or contents to be tested and uncomment the
*  """ if __name__ == "__main__":
      compress_file("notes.txt", "notes.huf")
        """ part in the main python file, then run the file the outputs will be in the terminal where there will be the original size, size after compression and space saved and there will be notes.huf file created automatically in which the header with the tree formation apears.
There is a file dedicated for testing all possible testing scenarios and cases specified in the assignment. Therefore, to see it get tested and checked whether all the cases are tested/passed successfully:
* Run python test.py at the terminal
* If the user wants to execute only the compression function, run (python huffman_compression_decompression.py compress <input_file> <output_file.huf>)
* If the user wants to execute only the decompression function, run (python huffman_compression_decompression.py decompress <input_file.huf> <restored_file>)
# Group members and contributions
1. Edlawit Desalegn UGR/4703/17    compression fuctions definition, created temporary test files, edited and finalized report, edited readme file
2. Eftiom Asefa UGR/1565/17        decompression functions definition, created and edited test file, edited report file, edited and finalized readme file
