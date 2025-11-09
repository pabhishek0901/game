import java.util.*;

public class CountEachElement {
    public static void main(String[] args) {
        int[] arr = {1, 2, 3, 2, 4, 1, 5, 5, 6};
        
        // Use a HashMap to store element counts
        Map<Integer, Integer> countMap = new HashMap<>();

        for (int num : arr) {
            // If num is already in map, increase its count by 1
            countMap.put(num, countMap.getOrDefault(num, 0) + 1);
        }

        // Display the counts
        System.out.println("Count of each element:");
        // for (Map.Entry<Integer, Integer> entry : countMap.entrySet()) {
            System.out.println(countMap);
        // }
    }
}
