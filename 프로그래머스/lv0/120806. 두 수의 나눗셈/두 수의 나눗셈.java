class Solution {
    public int solution(int num1, int num2) {
        int answer = 0;
        if (0 < num1 && num1 <= 100 && 0 < num2 && num2 <= 100) {
            answer = (int) ((double) num1 / num2 * 1000);
            // answer = num1 * 1000 / num2
        }
        return answer;
    }
}