package com.jk.explore.problems.leetcode.p0083.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class DeduplicateSortedListTest {

    private final DeduplicateSortedList solution = new DeduplicateSortedList();

    @Test
    void examples() {
        assertArrayEquals(new int[]{1, 2}, ListNode.toArray(solution.deleteDuplicates(ListNode.of(1, 1, 2))));
        assertArrayEquals(new int[]{1, 2, 3}, ListNode.toArray(solution.deleteDuplicates(ListNode.of(1, 1, 2, 3, 3))));
        assertArrayEquals(new int[]{4}, ListNode.toArray(solution.deleteDuplicates(ListNode.of(4, 4, 4))));
        assertNull(solution.deleteDuplicates(null));
    }
}
