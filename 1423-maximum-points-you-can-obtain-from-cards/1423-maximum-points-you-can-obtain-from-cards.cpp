class Solution {
public:
    int maxScore(vector<int>& cardPoints, int k) {
        auto leftsum=0;
        auto rightsum=0;
        auto maxsum=0;
        auto size= cardPoints.size();
        // fill the left sum upto k 
        for(auto i=0; i<k; ++i){
            leftsum+=cardPoints[i];
        }
        // decrease and increase rightsum
        maxsum=leftsum;
        for (auto i= k-1; i>=0; --i){
            leftsum-=cardPoints[i];
            rightsum+= cardPoints[size-k+i];
            maxsum= std::max(maxsum, leftsum+rightsum);
        }
        return maxsum;
    }
};