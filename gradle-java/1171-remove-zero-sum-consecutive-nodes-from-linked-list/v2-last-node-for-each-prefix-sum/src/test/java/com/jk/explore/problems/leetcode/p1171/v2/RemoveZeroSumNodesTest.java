package com.jk.explore.problems.leetcode.p1171.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class RemoveZeroSumNodesTest {

    private final RemoveZeroSumNodes solution = new RemoveZeroSumNodes();

    @Test
    void examples() {
        assertArrayEquals(new int[]{3, 1}, ListNode.toArray(solution.removeZeroSumSublists(ListNode.of(1, 2, -3, 3, 1))));
        assertArrayEquals(new int[]{1, 2, 4}, ListNode.toArray(solution.removeZeroSumSublists(ListNode.of(1, 2, 3, -3, 4))));
        assertArrayEquals(new int[]{1}, ListNode.toArray(solution.removeZeroSumSublists(ListNode.of(1, 2, 3, -3, -2))));
        assertNull(solution.removeZeroSumSublists(ListNode.of(1, -1)));
    }
}
