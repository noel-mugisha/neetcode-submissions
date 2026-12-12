class Solution {
    public int reverse(int x) {
        int reversed = 0;
        int MIN_VAL = Integer.MIN_VALUE, MAX_VAL = Integer.MAX_VALUE;

        while (x != 0) {
            int digit = x % 10;

            if (reversed < MIN_VAL / 10 ||  (reversed == MIN_VAL && digit < -8)) return 0;
            if (reversed > MAX_VAL / 10 ||  (reversed == MAX_VAL && digit > 7)) return 0;

            reversed = (reversed * 10) + digit;
            x /= 10;
        }

        return reversed;
    }
}
