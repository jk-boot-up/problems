package com.jk.explore.problems.leetcode.p0990.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class EquationsPossibleTest {

    private final EquationsPossible solution = new EquationsPossible();

    @Test
    void examples() {
        assertFalse(solution.equationsPossible(new String[]{"a==b","b!=a"}));
        assertTrue(solution.equationsPossible(new String[]{"b==a","a==b"}));
        assertFalse(solution.equationsPossible(new String[]{"a!=a"}));
        assertFalse(solution.equationsPossible(new String[]{"a==b","b!=c","c==a"}));
        assertTrue(solution.equationsPossible(new String[]{"a==b","c!=d","b==e"}));
    }
}
