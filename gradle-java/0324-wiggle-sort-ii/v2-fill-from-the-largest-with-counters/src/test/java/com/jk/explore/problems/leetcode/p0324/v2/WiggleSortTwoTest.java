package com.jk.explore.problems.leetcode.p0324.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.Arrays;

import static org.junit.jupiter.api.Assertions.*;

class WiggleSortTwoTest {

    private final WiggleSortTwo solution = new WiggleSortTwo();

    private void check(int... nums) {
        int[] a = nums.clone(), b = nums.clone();
        solution.wiggleSort(a);
        for (int i = 1; i < a.length; i++) assertTrue(i % 2 == 1 ? a[i - 1] < a[i] : a[i - 1] > a[i]);
        Arrays.sort(a);
        Arrays.sort(b);
        assertArrayEquals(b, a);
    }

    @Test
    void examples() {
        check(1, 5, 1, 1, 6, 4);
        check(1, 3, 2, 2, 3, 1);
        check(4, 5, 5, 6);
        check(1);
        check(1, 1, 2, 1, 2, 2, 1);
    }
}
