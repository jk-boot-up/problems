package com.jk.explore.problems.p1;

import lombok.*;

import java.util.ArrayList;
import java.util.Comparator;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Set;

/**
 * <p>
 * <br>
 <a href="https://leetcode.com/problems/3sum/">3sum</a>
 Given an integer array nums, return all the triplets [nums[i], nums[j], nums[k]] such that i != j, i != k, and j != k, and nums[i] + nums[j] + nums[k] == 0.
 Notice that the solution set must not contain duplicate triplets.
 </p>
 */
public class ThreeSum {

    /**
     * Sorts the numbers (keeping their original indices), then for each first number moves two pointers inwards.
     * Time complexity: O(n^2), space complexity: O(n)
     */
    public Set<Triplet> findTripletIndices(int[] numbers) {
        Set<Triplet> triplets = new LinkedHashSet<>();
        if(numbers == null || numbers.length < 3) {
            return triplets;
        }
        List<IndexedNumber> sorted = new ArrayList<>(numbers.length);
        for(int i=0; i < numbers.length; i++) {
            sorted.add(new IndexedNumber(numbers[i], i));
        }
        sorted.sort(Comparator.comparingInt(IndexedNumber::getNumber));
        for(int first=0; first < sorted.size() - 2; first++) {
            if(first > 0 && sameNumber(sorted, first, first - 1)) {
                continue;
            }
            int left = first + 1;
            int right = sorted.size() - 1;
            while(left < right) {
                long sum = (long) sorted.get(first).number + sorted.get(left).number + sorted.get(right).number;
                if(sum < 0) {
                    left++;
                } else if(sum > 0) {
                    right--;
                } else {
                    triplets.add(new Triplet(sorted.get(first), sorted.get(left), sorted.get(right)));
                    left++;
                    right--;
                    while(left < right && sameNumber(sorted, left, left - 1)) {
                        left++;
                    }
                }
            }
        }
        return triplets;
    }

    private boolean sameNumber(List<IndexedNumber> sorted, int one, int two) {
        return sorted.get(one).number == sorted.get(two).number;
    }

    @Getter
    @ToString
    @EqualsAndHashCode
    static class Triplet {
        private List<IndexedNumber> triplet = new ArrayList<>(3);

        public Triplet(IndexedNumber one, IndexedNumber two, IndexedNumber three) {
            triplet.add(one);
            triplet.add(two);
            triplet.add(three);
        }
    }

    @Getter
    @Setter
    @NoArgsConstructor
    @AllArgsConstructor
    @EqualsAndHashCode
    static class IndexedNumber {
        int number;
        int index;

        @Override
        public String toString() {
            return "(" + number + ":" + index+ ")";
        }

    }
}
