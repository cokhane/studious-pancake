class Solution {
    public boolean isPalindrome(int x) {
        String text = String.valueOf(x);
        String reversed = new StringBuilder(text).reverse().toString();
        return text.equals(reversed);
    }
}

public class Main {
    public static void main(String[] args) {
        Solution test = new Solution();
        System.out.println(test.isPalindrome(121));
        System.out.println(test.isPalindrome(-121));
        System.out.println(test.isPalindrome(10));
    }
}
