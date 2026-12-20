use std::collections::BTreeMap;
use std::env;
use std::fs;
use std::process::ExitCode;

// Для среднего достаточно суммы и количества. Сами оценки не храним.
// Default создаёт статистику с нулевыми значениями всех полей.
#[derive(Default, Debug)]
struct Stats {
    sum: u64,
    count: u64,
    failures: u64,
}

impl Stats {
    // Изменяемое заимствование позволяет обновить существующую запись.
    fn add(&mut self, grade: u8) {
        self.sum += u64::from(grade);
        self.count += 1;
        if grade == 2 {
            self.failures += 1;
        }
    }

    // У пустой выборки нет среднего. None исключает деление на ноль.
    fn average(&self) -> Option<f64> {
        match self.count {
            0 => None,
            n => Some(self.sum as f64 / n as f64),
        }
    }
}

// Названия предметов заимствуются из исходного текста.
// BTreeMap выводит их в порядке ключей без отдельной сортировки.
fn analyze(text: &str) -> Result<(BTreeMap<&str, Stats>, Stats), String> {
    let mut subjects = BTreeMap::new();
    let mut total = Stats::default();

    for (index, line) in text.lines().enumerate() {
        let line = line.trim();
        if line.is_empty() {
            continue;
        }
        // Нумерация для пользователя начинается с единицы.
        let number = index + 1;
        let (name, value) = line
            .split_once(';')
            .ok_or_else(|| format!("Строка {number}: нужен разделитель ;"))?;
        let name = name.trim();
        if name.is_empty() {
            return Err(format!("Строка {number}: не указан предмет"));
        }

        // Пропускаем только целые оценки от 2 до 5 включительно.
        let grade = value
            .trim()
            .parse::<u8>()
            .ok()
            .filter(|g| (2..=5).contains(g))
            .ok_or_else(|| format!("Строка {number}: нужна оценка от 2 до 5"))?;

        // При первом появлении предмета создаём пустую статистику.
        subjects
            .entry(name)
            .or_insert_with(Stats::default)
            .add(grade);
        total.add(grade);
    }

    if subjects.is_empty() {
        return Err("В файле нет оценок".into());
    }
    Ok((subjects, total))
}

// Одинаковое форматирование для предмета и итоговой строки.
fn print_row(name: &str, stats: &Stats) {
    if let Some(avg) = stats.average() {
        println!(
            "{name:<22} {:>6} {avg:>10.2} {:>8}",
            stats.count, stats.failures
        );
    }
}

fn run() -> Result<(), String> {
    // Без аргументов доступен встроенный пример даже при переносе exe.
    let text = match env::args_os().nth(1) {
        Some(path) => {
            fs::read_to_string(&path).map_err(|e| format!("Не удалось прочитать {path:?}: {e}"))?
        }
        None => include_str!("../examples/grades.txt").to_owned(),
    };

    // Сначала проверяем весь файл. При ошибке частичный отчёт не выводим.
    let (subjects, total) = analyze(&text)?;
    println!(
        "{:<22} {:>6} {:>10} {:>8}",
        "Предмет", "Оценок", "Средний", "Двоек"
    );
    for (name, stats) in &subjects {
        print_row(name, stats);
    }
    println!("{}", "-".repeat(49));
    print_row("Все предметы", &total);
    Ok(())
}

fn main() -> ExitCode {
    // Ошибки идут в stderr, код завершения можно проверить в терминале.
    match run() {
        Ok(()) => ExitCode::SUCCESS,
        Err(message) => {
            eprintln!("Ошибка: {message}");
            ExitCode::FAILURE
        }
    }
}

#[cfg(test)]
mod tests;
