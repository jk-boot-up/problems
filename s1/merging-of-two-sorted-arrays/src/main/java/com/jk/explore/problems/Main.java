package com.jk.explore.problems;

import java.util.Arrays;

public class Main {
    public static void main(String[] args) {
        int[] merged = new MergeSortedArrays().merge(new int[] {1, 3, 5}, new int[] {2, 4, 6, 8});
        System.out.println("Merged array: " + Arrays.toString(merged));
    }
}
