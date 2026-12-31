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
        lines.append(f"{i} {freq_dictionary[i]}\n".encode("ascii"))#fixed 22 byte header, increases the size of a small file like "BANANA" even if we are compressing but it wouldn't have that much effect if we are working with big files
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


        