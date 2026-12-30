class Solution {
    public int trap(int[] height) {
        System.out.println(height.length);
        int n = height.length;
        int[] left = new int[n + 1];
        int[] right = new int[n + 1];
        left[0] = 0;
        for (int i = 0; i < n; i++) {
            left[i + 1] = Math.max(left[i], height[i]);
        }
        right[n - 1] = 0;
        for (int i = n - 1; i > 0; i--) {
            right[i - 1] = Math.max(right[i], height[i]);
        }

        int result = 0;
        for (int i = 0; i < n; i++) {
            // System.out.println(i + "->" + left[i] + ", " + right[i]);
            result += Math.max(0, Math.min(left[i], right[i]) - height[i]);
        }
        return result;
    }
}
