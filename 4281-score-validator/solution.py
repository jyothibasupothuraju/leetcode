class Solution(object):
    def scoreValidator(self, events):
        """
        :type events: List[str]
        :rtype: List[int]
        """
        
        score=counter=0
        for i in range(0,len(events)):
            if events[i].isdigit():
                score=score+int(events[i]) 
            elif events[i]=="W":
                counter=counter+1
            elif events[i]=="WD":
                score=score+1
            elif events[i]=="NB":
                score=score+1
            if counter==10:
                break
        return [score,counter]
