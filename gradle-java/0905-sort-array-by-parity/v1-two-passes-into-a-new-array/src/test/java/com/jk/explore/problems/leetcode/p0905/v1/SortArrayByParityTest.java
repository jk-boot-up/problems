package com.jk.explore.problems.leetcode.p0905.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.Arrays;

import static org.junit.jupiter.api.Assertions.*;

class SortArrayByParityTest {

    private final SortArrayByParity solution = new SortArrayByParity();

    private void check(int... nums) {
        int[] out = solution.sortArrayByParity(nums.clone());
        boolean odd = false;
        for (int x : out) {
            if (x % 2 != 0) odd = true;
            else assertFalse(odd);
        }
        int[] a = nums.clone(), b = out.clone();
        Arrays.sort(a);
        Arrays.sort(b);
        assertArrayEquals(a, b);
    }

    @Test
    void examples() {
        check(3, 1, 2, 4);
        check(0);
        check(1, 3, 5);
        check(2, 7, 0, 9, 9, 4);
    }
}
