package com.jk.explore.problems;

/**
 * <a href="https://leetcode.com/problems/merge-sorted-array/">Merge Sorted Array</a>
 */
public class MergeSortedArrays {

    /**
     * Merges two sorted arrays into a new sorted array.
     * Time complexity: O(m + n), space complexity: O(m + n)
     */
    public int[] merge(int[] a, int[] b) {
        if(a == null || b == null) {
            throw new IllegalArgumentException("Sorted array(s) cannot be null");
        }
        int[] merged = new int[a.length + b.length];
        int aPointer = 0;
        int bPointer = 0;
        for(int i=0; i < merged.length; i++) {
            boolean takeA = bPointer == b.length || (aPointer < a.length && a[aPointer] <= b[bPointer]);
            merged[i] = takeA ? a[aPointer++] : b[bPointer++];
        }
        return merged;
    }

    /**
     * Merges b into a, where a holds m sorted numbers followed by room for the n numbers of b.
     * Fills a from the back, so no number is overwritten before it is used.
     * Time complexity: O(m + n), space complexity: O(1)
     */
    public void mergeInPlace(int[] a, int m, int[] b, int n) {
        if(a == null || b == null || m < 0 || n < 0 || b.length < n || a.length < m + n) {
            throw new IllegalArgumentException("a must have room for m + n numbers and b must hold n numbers");
        }
        int aPointer = m - 1;
        int bPointer = n - 1;
        int writePointer = m + n - 1;
        while(bPointer >= 0) {
            if(aPointer >= 0 && a[aPointer] > b[bPointer]) {
                a[writePointer--] = a[aPointer--];
            } else {
                a[writePointer--] = b[bPointer--];
            }
        }
    }
}
