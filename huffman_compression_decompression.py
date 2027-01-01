import heapq
import os
import sys#type of queue which does not only work on FIFO mode, but with the order we want/according to criterias specified
class huffman:
    def __init__(self,left,right,data,freq):
        self.freq=freq
        self.left=left
        self.right=right
        self.data=data
    
    def is_leaf(self):#checks whether a node is a leaf or not, by checking if there are .left and .right elements not None
        return self.left is None and self.right is None

def huffman_tree(freq_dictionary):
    if not freq_dictionary:
        return None
    heap=[]
    for data,freq in sorted (freq_dictionary.items()):
        heap.append((freq,data, huffman(None,None,data,freq)))
    heapq.heapify(heap)#unlike queue (always FIFO) it prioritizes the order of items based on given criteria here it order first with freq, and if there is a tie between two frequencies with byte_value and then it stores all the three ones(frequency, value, huffman node)
    
    while len(heap)>1:
        first_value=heapq.heappop(heap)#this onw would be the first item at the heap, which has the lowest frequecy it gets removed when we use heappop, so the next heap[0] would indicate the second item with lowest frequency
        freq1=first_value[0]#since it is created as (freq,data, huffman(None,None,data,freq)
        min_value1=first_value[1]
        left=first_value[2]
        
        second_value=heapq.heappop(heap)#this will remove and return the second node with lowest freq (since the first one deleted or removed already we would get the second node with the second lowest frequency)
        freq2=second_value[0]
        min_value2=second_value[1]
        right=second_value[2]
        
        parent_node=huffman(left,right,min(min_value1,min_value2),freq1+freq2)
        heapq.heappush(heap, (freq1+freq2, min(min_value1, min_value2),parent_node))
    return heap[0][2]

def count_occurance(data):#data is read in (rb--binary mode) notation so it is already the ASCII value of the letters, so it can be written as it is and since ASCII values are unique it can be used as a key for dictionarys
    dictionary={}
    for i in data:
        dictionary[i]=dictionary.get(i,0)+1
    return dictionary

def bit_traversal(node):
    if not node:
        return {}
    if node.is_leaf():
        return {node.data: ""}
    
    bits={}
    traversal=[(node, "")]
    while traversal:
        new_node, position=traversal.pop() 
        if new_node.is_leaf():
            bits[new_node.data]=position
        else:
            if new_node.right is not None:
                traversal.append((new_node.right, position+"1"))
            if new_node.left is not None:
                traversal.append((new_node.left,position+"0"))
    return bits

def header(freq_dictionary):
    length=len(freq_dictionary)
    lines=[b"HUF1\n", f"{length}\n".encode("ascii")]
    
    for i in sorted (freq_dictionary.keys()):
        lines.append(f"{i} {freq_dictionary[i]}\n".encode("ascii"))#fixed 22 byte header, increases the size of a small file like "BANANA" even if we are compressing but it wouldn't have that much effect if we are working with big files and files with lower number of distinct characters
    return b"".join(lines)

def bit_packing(data, bits):
    packed=bytearray() 
    current_bit=0
    count=0 
    
    for i in data:
        for j in bits[i]:
            current_bit=current_bit*2 + int(j) # when we multiply a binary number by 2 it will shiftto the left like a 10 index(decimal) would move when we multiply it by 10
            count+=1
            if count==8:
                packed.append(current_bit) 
                current_bit=0
                count=0 
    
    if count>0:
        for i in range (8-count):
            current_it=current_bit*2
        packed.append(current_bit)
    return bytes(packed)

def compress_file(input_file, output_file):
    f=None
    try:
        f=open(input_file, "rb")
        input_data=f.read() 
    except OSError as error:
        raise RuntimeError(f"can not read '{input_file}', {error}") from error 
    finally:
        if f is not None:  
            f.close()#we should call close() since we want it to exit from the file that it finished its work in there
    
    original_size=len(input_data)
    freq_dictionary=count_occurance(input_data)
    length=len(freq_dictionary) 
    header_value= header(freq_dictionary)  
    
    if length <= 1:
        packed_bytes=b""
    else:
        root_node=huffman_tree(freq_dictionary) 
        bits=bit_traversal(root_node)
        packed_bytes=bit_packing(input_data, bits)
    
    f=None
    try: 
        f=open(output_file, "wb")
        f.write(header_value)
        f.write(packed_bytes)
    except OSError as error:
        raise RuntimeError(f"can not write '{output_file}', {error}") from error
    
    compressed_size=len(header_value)+ len(packed_bytes)
    print(f"original size before compression= {original_size}")
    print(f"size after compressed = {compressed_size}")
    if original_size==0:
        print("space saved: N/A")
    else:
        saved_space=100*(1-(compressed_size/original_size))
        print(f"space saved: {saved_space}")
""" if __name__ == "__main__":
      compress_file("notes.txt", "notes.huf")
        """
#lets check the compression functions before we work on decompression functions, created a file called notes.txt in the folder where the trial.py exists, containing only BANANA with no spaces and have done python trial.py at the terminal inside the folder they are in
#the file size compressed > the original one because we created a 22 byte header which made it 22+2=24 but the roriginal file gor shrinked form 6 to 2 bytes
def read_line(data,count):
    space1=data.find(b"\n",count)
    if space1 == -1:
        raise ValueError("incorrect header, data end before new line feed")
    line= data[count:space1]
    next_space=space1+1
    return line, next_space#indicators for decompress which files are already read and where should the next read start

def check_byte(data, call_name):
    try:
        text=data.decode("ascii")
    except UnicodeDecodeError as error:
        raise ValueError(f"invalid ascii '{call_name}': {data}") from error
    if (text.isdigit()==False) or (len(text)>1 and text.startswith("0")):
        raise ValueError(f'invalid decimal format(text not digit or occurance of 0 before a decimal value) in {call_name}: {text}')
    return int(text)
def decompress_file(input_file,output_file):
    f = None
    try:
        f = open(input_file,"rb")
        input_data = f.read()
    except OSError as error :
        raise RuntimeError(f"can not read '{input_file}', {error}") from error
    finally:
        if f is not None: 
            f.close()  # We want to close since we have finished and has to exit the file 
    count = 0
    Signiture_line,count = read_line(input_data,count)
    if Signiture_line != b"HUF1":
        raise ValueError(f"Invalid signature, Expected 'HUF1' got {Signiture_line}")
    byte_line , count = read_line(input_data,count)
    checked_byte = check_byte (byte_line,"check the counts of different bytes existing in the file")
    if (checked_byte<0 or checked_byte>256):
        raise ValueError(f"byte{byte_line} is out of range (not in range 0-256),{checked_byte}")
    freq_dictionary = {}
    prev_byte = -1
    total_frequency = 0 
    for i in range (checked_byte):
        if count >= len(input_data):
            raise ValueError(f"checked byte don't match with the frequency dictionary, expected {checked_byte} keys but got {i}")
        current_line , count = read_line(input_data,count)
        parts = current_line.split(b" ")
        if len(parts)!= 2 :
            raise ValueError(f"{current_line} has extra spaces unlike the requirement")
        value = check_byte(parts[0],"byte value")
        freq = check_byte(parts[1], "frequency byte")
        if value < 0 or value > 255 :
            raise ValueError(f"value out of range (0-256), {value}")
        if value <= prev_byte:
            raise ValueError(f"frequency dictionary not in acesnding order at {value}")
        if freq <= 0 :
            raise ValueError(f"frequency can not have negative value, {value}:{freq}")
        prev_byte = value
        freq_dictionary[value] = freq
        total_frequency+= freq
    remaining=input_data[count:] 
    if checked_byte == 0: # which means there is no character
        if len(remaining):
            raise ValueError(f"if checked bytes are zero there should have been no remianing bytes")
        restored = b""
    elif checked_byte == 1: # ther is only one character 
        if len(remaining): #there is only one character but still there are character that are not vissited yet would be an error
           raise ValueError("only one checked byted should have omited the remaining byte")
        only_byte = list(freq_dictionary.keys())[0]#if there is only one character through out the file like "AAAAAAAAAA" it would be 65 with freq 10 and the total_frequency would be equal to 10 as well so having the character*total_frequency would give the origina file
        restored = bytes([only_byte]) * total_frequency 
    else :
        root = huffman_tree(freq_dictionary)
        output=bytearray() 
        current_node=root
        for i in remaining:
            for j in range(7,-1,-1):
                byte=(i >> j)&1
                current_node=current_node.left if byte==0 else current_node.right
                if current_node==None:
                    raise ValueError("There was expected a node")
                if current_node.is_leaf():
                    output.append(current_node.data) 
                    current_node=root
                    if len(output)==total_frequency:
                        break
        if len(output) < total_frequency:
            raise ValueError(f"only {len(output)} bytes decoded while {total_frequency} bytes expected")
        restored = bytes(output)
    f = None 
    try:
        f = open(output_file, "wb")  # writable byte
        input_data = f.write(restored) 
    except OSError as error :
        raise RuntimeError(f"can not read '{output_file}', {error}") from error   
    finally :
        if f is not None :
            f.close()  
def main():
    if len(sys.argv)!=4 or sys.argv[1] not in ("compress", "decompress"):
        print("python3 huffman.py compresses input_file to output_file, python 3 huffman.py decompresses output_file to input_file", file=sys.stderr,)
        sys.exit(2)
    mode, src, dst= sys.argv[1], sys.argv[2], sys.argv[3]
    try: 
        if mode == "compress":
            compress_file(src,dst)
        else :
            decompress_file(src,dst)
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        if os.path.exists(dst):
            try:
                os.remove(dst)
            except OSError:
                pass
        sys.exit(1)
         
    
if __name__ == "__main__":
    main()

