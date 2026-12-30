class Solution {
public:
    int lengthOfLongestSubstring(string s) {
        int left=0;
        std::unordered_set<char> hsh;
        int maxlen= 0;
        for (int right=0; right< s.size(); ++right){
            while(hsh.count(s[right])==true){
                hsh.erase(s[left]);
                left+=1;
            }
            hsh.insert(s[right]);
            maxlen=std::max(right-left+1, maxlen);
            
        }
        return maxlen;
    }
};