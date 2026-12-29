package com.jk.explore.problems.leetcode.p1689.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class DeciBinaryPartitionTest {

    private final DeciBinaryPartition solution = new DeciBinaryPartition();

    @Test
    void examples() {
        assertEquals(3, solution.minPartitions("32"));
        assertEquals(8, solution.minPartitions("82734"));
        assertEquals(9, solution.minPartitions("27346209830709182346"));
    }
}
