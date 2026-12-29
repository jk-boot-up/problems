package com.jk.explore.problems.leetcode.p3217.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class DeleteNodesInArrayTest {

    private final DeleteNodesInArray solution = new DeleteNodesInArray();

    @Test
    void examples() {
        assertArrayEquals(new int[]{4, 5}, ListNode.toArray(solution.modifiedList(new int[]{1, 2, 3}, ListNode.of(1, 2, 3, 4, 5))));
        assertArrayEquals(new int[]{2, 2, 2}, ListNode.toArray(solution.modifiedList(new int[]{1}, ListNode.of(1, 2, 1, 2, 1, 2))));
        assertArrayEquals(new int[]{1, 2, 3, 4}, ListNode.toArray(solution.modifiedList(new int[]{5}, ListNode.of(1, 2, 3, 4))));
    }
}
