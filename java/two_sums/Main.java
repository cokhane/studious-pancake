import java.util.Arrays;

public class Main {
  public static void main(String[] args) {
    Solution s = new Solution();
    int[] result = s.twoSum(new int[]{2, 15, 11, 7}, 9);
    System.out.println(Arrays.toString(result));
  }
}

class Solution {
    public int[] twoSum(int[] nums, int target) {
    
      int temp = 0;

      for( int i = 1; i < nums.length; i++){ 
        
        if( (nums[temp] + nums[i]) == target  ) {
          int[] array_int = new int[]{temp,i};
          System.out.println(Arrays.toString(array_int));
          return array_int;
        }

        if ( i + 1 == nums.length ) {
          temp = temp + 1;
          i = 1;
        }
      }

      return new int[]{0, 0};
    }
}