package com.jk.explore.problems.leetcode.p1095.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class FindInMountainArrayTest {

    private final FindInMountainArray solution = new FindInMountainArray();

    private int find(int target, int... a) {
        return solution.findInMountainArray(target, new FindInMountainArray.MountainArray() {
            public int get(int index) {
                return a[index];
            }

            public int length() {
                return a.length;
            }
        });
    }

    @Test
    void examples() {
        assertEquals(2, find(3, 1, 2, 3, 4, 5, 3, 1));
        assertEquals(-1, find(3, 0, 1, 2, 4, 2, 1));
        assertEquals(3, find(9, 1, 3, 5, 9, 2));
        assertEquals(4, find(2, 1, 3, 5, 9, 2));
        assertEquals(0, find(1, 1, 5, 1));
    }
}
