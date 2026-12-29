package com.jk.explore.problems.leetcode.p0203.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class RemoveListElementsTest {

    private final RemoveListElements solution = new RemoveListElements();

    @Test
    void examples() {
        assertArrayEquals(new int[]{1, 2, 3, 4, 5}, ListNode.toArray(solution.removeElements(ListNode.of(1, 2, 6, 3, 4, 5, 6), 6)));
        assertNull(solution.removeElements(null, 1));
        assertNull(solution.removeElements(ListNode.of(7, 7, 7, 7), 7));
        assertArrayEquals(new int[]{2}, ListNode.toArray(solution.removeElements(ListNode.of(1, 2), 1)));
    }
}
