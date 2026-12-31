import heapq#type of queue which does not only work on FIFO mode, but with the order we want/according to criterias specified
class huffman:
    def __init__(self,left,right,data,freq):
        self.freq=freq
        self.left=left
        self.right=right
        self.data=data
    
    def is_leaf(self):#checks whether a node is a leaf or not, by checking if there are .left and .right elements not None
        return self.left is None and self.right is None
    