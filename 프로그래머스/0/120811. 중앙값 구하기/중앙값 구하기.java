import java.util.*;

class Solution {
    public int solution(int[] array) {
        Arrays.sort(array);
        int temp = array.length/2;
        return array[temp];
    }
}