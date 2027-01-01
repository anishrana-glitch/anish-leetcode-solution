class Solution {
public:
    int majorityElement(vector<int>& nums) {
        int candidate = 0;
        int vote_count = 0;
        for (int num : nums){
            if (vote_count == 0){
                candidate = num;
            }
            if(num == candidate){
                vote_count++;
            }
            else{
                vote_count--;
            }
        }
        return candidate;
    }
};