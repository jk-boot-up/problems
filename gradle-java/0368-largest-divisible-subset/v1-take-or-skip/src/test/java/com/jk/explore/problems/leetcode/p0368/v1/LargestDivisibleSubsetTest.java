package com.jk.explore.problems.leetcode.p0368.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collections;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class LargestDivisibleSubsetTest {

    private final LargestDivisibleSubset solution = new LargestDivisibleSubset();

    private void check(int size, int... nums) {
        List<Integer> out = new ArrayList<>(solution.largestDivisibleSubset(nums.clone()));
        assertEquals(size, out.size());
        Collections.sort(out);
        for (int i = 0; i < size; i++) {
            int x = out.get(i);
            assertTrue(Arrays.stream(nums).anyMatch(y -> y == x));
            for (int j = 0; j < i; j++) assertEquals(0, x % out.get(j));
        }
    }

    @Test
    void examples() {
        check(2, 1, 2, 3);
        check(4, 1, 2, 4, 8);
        check(1, 7);
        check(4, 3, 4, 16, 8, 2);
        check(6, 9, 18, 54, 90, 108, 180, 360, 540, 720);
    }
}
