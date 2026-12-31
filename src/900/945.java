class Solution {
    public int minIncrementForUnique(int[] nums) {
        Arrays.sort(nums);
        int n = nums.length;
        int result = 0;
        int least = nums[0];
        for(int i = 0;i<n;i++) {
            if(nums[i] < least) {
                result += Math.abs(nums[i] - least);
                least++;
            } else {
                least = nums[i] + 1;
            }
            
        }
        // 0 1 1 2 2
        return result;   
    }
}
