package com.jk.explore.problems.leetcode.p2011.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class VariableOperationsTest {

    private final VariableOperations solution = new VariableOperations();

    @Test
    void examples() {
        assertEquals(1, solution.finalValueAfterOperations(new String[]{"--X","X++","X++"}));
        assertEquals(3, solution.finalValueAfterOperations(new String[]{"++X","++X","X++"}));
        assertEquals(0, solution.finalValueAfterOperations(new String[]{"X++","++X","--X","X--"}));
    }
}
