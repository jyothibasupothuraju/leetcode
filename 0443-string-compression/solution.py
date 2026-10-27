class Solution(object):
    def compress(self, chars):
        """
        :type chars: List[str]
        :rtype: int
        """
        d = []
        i = 0

        while i < len(chars):
            ch = chars[i]
            count = 0

            while i < len(chars) and chars[i] == ch:
                count += 1
                i += 1

            d.append({ch: count})

        result = []

        for group in d:
            for ch, count in group.items():
                result.append(ch)
                if count > 1:
                    result.extend(str(count))

        chars[:len(result)] = result
        return len(result)
