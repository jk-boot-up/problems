package com.jk.explore.problems.leetcode.p0690.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class EmployeeImportanceTest {

    private final EmployeeImportance solution = new EmployeeImportance();

    private EmployeeImportance.Employee employee(int id, int importance, Integer... below) {
        return new EmployeeImportance.Employee(id, importance, List.of(below));
    }

    @Test
    void examples() {
        assertEquals(11, solution.getImportance(List.of(employee(1, 5, 2, 3), employee(2, 3), employee(3, 3)), 1));
        assertEquals(-3, solution.getImportance(List.of(employee(1, 2, 5), employee(5, -3)), 5));
        assertEquals(10, solution.getImportance(List.of(employee(4, 4), employee(1, 1, 2), employee(3, 3, 4), employee(2, 2, 3)), 1));
    }
}
