package com.jk.explore.problems.leetcode.p1669.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MergeInBetweenTest {

    private final MergeInBetween solution = new MergeInBetween();

    @Test
    void examples() {
        assertArrayEquals(new int[]{10, 1, 13, 1000000, 1000001, 1000002, 5}, ListNode.toArray(solution.mergeInBetween(ListNode.of(10, 1, 13, 6, 9, 5), 3, 4, ListNode.of(1000000, 1000001, 1000002))));
        assertArrayEquals(new int[]{0, 1, 70, 71, 72, 6}, ListNode.toArray(solution.mergeInBetween(ListNode.of(0, 1, 2, 3, 4, 5, 6), 2, 5, ListNode.of(70, 71, 72))));
        assertArrayEquals(new int[]{1, 9, 3}, ListNode.toArray(solution.mergeInBetween(ListNode.of(1, 2, 3), 1, 1, ListNode.of(9))));
    }
}
