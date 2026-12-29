package com.jk.explore.problems.leetcode.p1019.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class NextLargerNodesTest {

    private final NextLargerNodes solution = new NextLargerNodes();

    @Test
    void examples() {
        assertArrayEquals(new int[]{5, 5, 0}, solution.nextLargerNodes(ListNode.of(2, 1, 5)));
        assertArrayEquals(new int[]{7, 0, 5, 5, 0}, solution.nextLargerNodes(ListNode.of(2, 7, 4, 3, 5)));
        assertArrayEquals(new int[]{0, 0}, solution.nextLargerNodes(ListNode.of(3, 3)));
    }
}
