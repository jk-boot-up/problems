package com.jk.explore.problems.leetcode.p1399.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class LargestDigitSumGroupsTest {

    private final LargestDigitSumGroups solution = new LargestDigitSumGroups();

    @Test
    void examples() {
        assertEquals(4, solution.countLargestGroup(13));
        assertEquals(2, solution.countLargestGroup(2));
        assertEquals(6, solution.countLargestGroup(15));
        assertEquals(5, solution.countLargestGroup(24));
        assertEquals(1, solution.countLargestGroup(10000));
    }
}
