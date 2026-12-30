package com.jk.explore.problems.leetcode.p1436.v1;

import java.util.List;

public class DestinationCity {

    public String destCity(List<List<String>> paths) {
        String city = paths.get(0).get(1);
        for (int i = 0; i < paths.size(); i++) {
            if (!paths.get(i).get(0).equals(city)) continue;
            city = paths.get(i).get(1);
            i = -1; // search again from the beginning
        }
        return city;
    }
}
