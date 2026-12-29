package com.jk.explore.problems.leetcode.p0725.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class SplitListToPartsTest {

    private final SplitListToParts solution = new SplitListToParts();

    private void check(int[][] expected, ListNode head) {
        ListNode[] parts = solution.splitListToParts(head, expected.length);
        assertEquals(expected.length, parts.length);
        for (int i = 0; i < parts.length; i++) assertArrayEquals(expected[i], parts[i] == null ? new int[0] : ListNode.toArray(parts[i]));
    }

    @Test
    void examples() {
        check(new int[][]{{1}, {2}, {3}, {}, {}}, ListNode.of(1, 2, 3));
        check(new int[][]{{1, 2, 3, 4}, {5, 6, 7}, {8, 9, 10}}, ListNode.of(1, 2, 3, 4, 5, 6, 7, 8, 9, 10));
        check(new int[][]{{}, {}}, null);
    }
}
