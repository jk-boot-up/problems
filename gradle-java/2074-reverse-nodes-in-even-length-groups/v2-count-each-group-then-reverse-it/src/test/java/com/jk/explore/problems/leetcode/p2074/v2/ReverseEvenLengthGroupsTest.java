package com.jk.explore.problems.leetcode.p2074.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ReverseEvenLengthGroupsTest {

    private final ReverseEvenLengthGroups solution = new ReverseEvenLengthGroups();

    @Test
    void examples() {
        assertArrayEquals(new int[]{5, 6, 2, 3, 9, 1, 4, 8, 3, 7}, ListNode.toArray(solution.reverseEvenLengthGroups(ListNode.of(5, 2, 6, 3, 9, 1, 7, 3, 8, 4))));
        assertArrayEquals(new int[]{1, 0, 1, 6}, ListNode.toArray(solution.reverseEvenLengthGroups(ListNode.of(1, 1, 0, 6))));
        assertArrayEquals(new int[]{1, 0, 1, 5, 6}, ListNode.toArray(solution.reverseEvenLengthGroups(ListNode.of(1, 1, 0, 6, 5))));
        assertArrayEquals(new int[]{2, 1}, ListNode.toArray(solution.reverseEvenLengthGroups(ListNode.of(2, 1))));
    }
}
