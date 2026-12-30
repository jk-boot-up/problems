package com.jk.explore.problems.leetcode.p1491.v1;

import java.util.Arrays;

public class AverageSalary {

    public double average(int[] salary) {
        Arrays.sort(salary);
        double sum = 0;
        for (int i = 1; i < salary.length - 1; i++) sum += salary[i];
        return sum / (salary.length - 2);
    }
}
