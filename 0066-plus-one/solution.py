class Solution(object):
    def plusOne(self, digits):
        """
        :type digits: List[int]
        :rtype: List[int]
        """
      
        num_str = ""
        for d in digits:
            num_str = num_str + str(d)
        
        # Step 2: convert that string into an actual integer
        num = int(num_str)
        
        # Step 3: add 1
        num = num + 1
        
        # Step 4: convert back to string so we can go char by char
        num_str = str(num)
        
        # Step 5: build the new list of digits
        result = []
        for ch in num_str:
            result.append(int(ch))
        
        return result        
