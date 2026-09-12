class Solution(object):
    def countSpecialIntegers(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        index_map={}
        for index,num in enumerate(nums):
            if num not in index_map:
                index_map[num]=[]
            index_map[num].append(index)
        s_c=0
        for indices in index_map.values():
            if len(indices)==3:
                if indices[1]-indices[0]==indices[2]-indices[1]:
                    s_c+=1
        return s_c

