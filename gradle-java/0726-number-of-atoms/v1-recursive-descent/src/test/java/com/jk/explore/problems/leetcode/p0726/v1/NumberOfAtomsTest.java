package com.jk.explore.problems.leetcode.p0726.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class NumberOfAtomsTest {

    private final NumberOfAtoms solution = new NumberOfAtoms();

    @Test
    void examples() {
        assertEquals("H2O", solution.countOfAtoms("H2O"));
        assertEquals("H2MgO2", solution.countOfAtoms("Mg(OH)2"));
        assertEquals("K4N2O14S4", solution.countOfAtoms("K4(ON(SO3)2)2"));
        assertEquals("Be32", solution.countOfAtoms("Be32"));
        assertEquals("HO", solution.countOfAtoms("(OH)"));
    }
}
