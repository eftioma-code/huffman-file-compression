import heapq#type of queue which does not only work on FIFO mode, but with the order we want/according to criterias specified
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
        
#lets check the compression functions before we work on decompression functions, created a file called notes.txt in the folder where the trial.py exists, containing only BANANA with no spaces and have done python trial.py at the terminal inside the folder they are in
#the file size compressed > the original one because we created a 22 byte header which made it 22+2=24 but the roriginal file gor shrinked form 6 to 2 bytes
if __name__ == "__main__":
    compress_file("notes.txt", "notes.huf")

        