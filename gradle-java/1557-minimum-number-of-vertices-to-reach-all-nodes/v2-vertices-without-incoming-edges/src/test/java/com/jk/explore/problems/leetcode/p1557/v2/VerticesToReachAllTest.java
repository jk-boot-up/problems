package com.jk.explore.problems.leetcode.p1557.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class VerticesToReachAllTest {

    private final VerticesToReachAll solution = new VerticesToReachAll();

    @Test
    void examples() {
        assertEquals(List.of(0, 3), solution.findSmallestSetOfVertices(6, List.of(List.of(0, 1), List.of(0, 2), List.of(2, 5), List.of(3, 4), List.of(4, 2))));
        assertEquals(List.of(0, 2, 3), solution.findSmallestSetOfVertices(5, List.of(List.of(0, 1), List.of(2, 1), List.of(3, 1), List.of(1, 4), List.of(2, 4))));
    }
}
