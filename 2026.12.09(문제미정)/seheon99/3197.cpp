#include <iostream>
#include <utility>
#include <queue>

const int MAX_WIDTH = 1'500;
const int MAX_HEIGHT = 1'500;

const int dx[] = {1, 0, -1, 0};
const int dy[] = {0, 1, 0, -1};

int main(void) {
    std::ios_base::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int width, height;
    std::cin >> height >> width;

    char map[MAX_HEIGHT][MAX_WIDTH + 1];
    std::cin.ignore();
    for (int y = 0; y < height; y++) {
        std::cin.getline(map[y], MAX_WIDTH + 1);
    }

    std::queue<std::pair<int, int>> water;
    std::queue<std::pair<int, int>> swan;
    bool visited[MAX_HEIGHT][MAX_WIDTH] = {};
    for (int y = 0; y < height; y++) {
        for (int x = 0; x < width; x++) {
            if (map[y][x] == 'L' && swan.empty()) {
                map[y][x] = '.';
                visited[y][x] = true;
                swan.push({ x, y });
            }
            if (map[y][x] == 'L' || map[y][x] == '.') {
                for (int i = 0; i < 4; i++) {
                    int xi = x + dx[i];
                    int yi = y + dy[i];
                    if (xi >= 0 && xi < width && yi >= 0 && yi < height && map[yi][xi] == 'X') {
                        water.push({ x, y });
                        break;
                    }
                }
            }
        }
    }

    int t = 0;
    while (true) {
        t += 1;

        std::queue<std::pair<int, int>> next_water;
        while (!water.empty()) {
            auto [ x, y ] = water.front();
            water.pop();

            for (int i = 0; i < 4; i++) {
                int xi = x + dx[i];
                int yi = y + dy[i];
                if (xi >= 0 && xi < width && yi >= 0 && yi < height) {
                    if (map[yi][xi] == 'X') {
                        map[yi][xi] = '.';
                        next_water.push({ xi, yi });
                    }
                }
            }
        }
        water = next_water;

        std::queue<std::pair<int, int>> next_swan;
        while (!swan.empty()) {
            auto [ x, y ] = swan.front();
            swan.pop();

            for (int i = 0; i < 4; i++) {
                int xi = x + dx[i];
                int yi = y + dy[i];
                if (xi >= 0 && xi < width && yi >= 0 && yi < height && !visited[yi][xi]) {
                    if (map[yi][xi] == '.') {
                        swan.push({ xi, yi });
                        visited[yi][xi] = true;
                    } else if (map[yi][xi] == 'X') {
                        next_swan.push({ xi, yi });
                        visited[yi][xi] = true;
                    } else if (map[yi][xi] == 'L') {
                        std::cout << t << std::endl;
                        return 0;
                    }
                }
            }
        }
        swan = next_swan;
    }

    return -1;
}
