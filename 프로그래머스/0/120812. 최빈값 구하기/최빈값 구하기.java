class Solution {
    public int solution(int[] array) {
        int[] count = new int[1000];
        
        for (int i=0; i<array.length; i++) {
            int j = array[i];
            count[j]++;
        }
        
        int max = 0;
        int answer = 0;
        
        for (int i=0; i<count.length; i++) {
            if (count[i] > max) {
                max = count[i];
                answer = i;
            } else if (max == count[i]) {
                answer = -1;
            }
        }
        return answer;
    }
}