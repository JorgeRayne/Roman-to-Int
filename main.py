class Solution(object):
    def romanToInt(self, s):
        """
        :type s: str
        :rtype: int
        """
        
        romans = {
            'I': 1,
            'V': 5,
            'X': 10,
            'L': 50,
            'C': 100,
            'D':500,
            'M': 1000
        }
        results = 0
        for i in range(len(s)):
            value = romans[s[i]]
            if i + 1 < len(s) and value < romans[s[i + 1]]:
                results -= value
            else: 
                 results += value
        return results


if __name__ == '__main__':
    test = Solution()
    t = test.romanToInt('XM')
    print(t)