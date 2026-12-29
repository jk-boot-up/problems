package com.jk.explore.problems.leetcode.p0540.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class SingleElementSortedTest {

    private final SingleElementSorted solution = new SingleElementSorted();

    @Test
    void examples() {
        assertEquals(2, solution.singleNonDuplicate(new int[]{1, 1, 2, 3, 3, 4, 4, 8, 8}));
        assertEquals(10, solution.singleNonDuplicate(new int[]{3, 3, 7, 7, 10, 11, 11}));
        assertEquals(5, solution.singleNonDuplicate(new int[]{5}));
        assertEquals(1, solution.singleNonDuplicate(new int[]{1, 2, 2, 3, 3}));
        assertEquals(9, solution.singleNonDuplicate(new int[]{2, 2, 3, 3, 9}));
    }
}
