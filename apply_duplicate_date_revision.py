#!/usr/bin/env python3
"""Ek-16_v2 app/index.tsx dosyasına mükerrer tarih revizyonunu güvenli biçimde uygular."""

from __future__ import annotations

import shutil
import sys
from pathlib import Path


def replace_once(text: str, old: str, new: str, label: str) -> str:
    count = text.count(old)
    if count != 1:
        raise RuntimeError(
            f"{label}: Beklenen kod parçası {count} kez bulundu. "
            "Dosya sürümü beklenenden farklı olduğu için işlem durduruldu."
        )
    return text.replace(old, new, 1)


def main() -> int:
    repo_root = Path.cwd()
    target = repo_root / "app" / "index.tsx"

    if not target.is_file():
        print("Hata: app/index.tsx bulunamadı. Betiği Ek-16_v2 depo kökünde çalıştırın.", file=sys.stderr)
        return 1

    original = target.read_text(encoding="utf-8")
    text = original

    text = replace_once(
        text,
        "  const draft = useMemo(() => createDraft(allRecords), [allRecords]);\n",
        """  const draft = useMemo(() => createDraft(allRecords), [allRecords]);

  const selectedDraftRecordIdentities = useMemo(
    () => new Set(draft.selectedRecords.map(recordIdentity)),
    [draft.selectedRecords],
  );

  const duplicateDateCounts = useMemo(() => {
    const counts = new Map<string, number>();
    allRecords.forEach((record) => {
      if (!record.dateIso) return;
      counts.set(record.dateIso, (counts.get(record.dateIso) || 0) + 1);
    });
    return counts;
  }, [allRecords]);

  const matchingDateRecordCount = useMemo(() => {
    const isoDate = parseDateToIso(date);
    if (!isoDate) return 0;
    return allRecords.filter(
      (record) => record.dateIso === isoDate && record.id !== editingId,
    ).length;
  }, [allRecords, date, editingId]);
""",
        "Taslak ve mükerrer tarih hesaplamaları",
    )

    text = replace_once(
        text,
        "      Alert.alert('İşlem başarılı', isEditing ? 'Kayıt güncellendi.' : 'Yeni kayıt eklendi.');\n",
        """      const duplicateDateMessage =
        matchingDateRecordCount > 0
          ? ' Aynı tarih kullanılmasına izin verildi; OJT taslağında bu gün için yalnızca bir kayıt uygun sayılır.'
          : '';
      Alert.alert(
        'İşlem başarılı',
        `${isEditing ? 'Kayıt güncellendi.' : 'Yeni kayıt eklendi.'}${duplicateDateMessage}`,
      );
""",
        "Kayıt başarı mesajı",
    )

    text = replace_once(
        text,
        """  const renderRecordCard = (item: LogbookRecord) => {
    const task = getTaskById(item.taskNo);
    const deleting = deletingId === item.id;
""",
        """  const renderRecordCard = (item: LogbookRecord) => {
    const task = getTaskById(item.taskNo);
    const deleting = deletingId === item.id;
    const duplicateDateCount = item.dateIso ? duplicateDateCounts.get(item.dateIso) || 0 : 0;
    const isDuplicateDate = duplicateDateCount > 1;
    const isSelectedForDraft = selectedDraftRecordIdentities.has(recordIdentity(item));
""",
        "Kayıt kartı durumu",
    )

    text = replace_once(
        text,
        """        <Text style={styles.recordDescription}>{item.description || '-'}</Text>

        <View style={styles.actionRow}>
""",
        """        <Text style={styles.recordDescription}>{item.description || '-'}</Text>

        {isDuplicateDate ? (
          <View
            style={[
              styles.duplicateDateNotice,
              isSelectedForDraft
                ? styles.duplicateDateNoticeSelected
                : styles.duplicateDateNoticeRejected,
            ]}
          >
            <Text
              style={[
                styles.duplicateDateNoticeText,
                isSelectedForDraft
                  ? styles.duplicateDateNoticeTextSelected
                  : styles.duplicateDateNoticeTextRejected,
              ]}
            >
              {isSelectedForDraft
                ? 'Uygun — mükerrer tarih için OJT taslağına bu kayıt seçildi.'
                : 'Bu iş için uygun değil — aynı tarih kullanıldı.'}
            </Text>
          </View>
        ) : null}

        <View style={styles.actionRow}>
""",
        "Kayıt kartı mükerrer tarih uyarısı",
    )

    text = replace_once(
        text,
        """            <TextInput
              style={styles.input}
              value={date}
              onChangeText={setDate}
              placeholder="YYYY-MM-DD"
              editable={!isBusy}
            />

            <Text style={styles.label}>Ek-16 İş Türü</Text>
""",
        """            <TextInput
              style={styles.input}
              value={date}
              onChangeText={setDate}
              placeholder="YYYY-MM-DD"
              editable={!isBusy}
            />
            {matchingDateRecordCount > 0 ? (
              <View style={styles.duplicateDateFormWarning}>
                <Text style={styles.duplicateDateFormWarningText}>
                  Bu tarihte {matchingDateRecordCount} kayıt bulunuyor. Yeni iş kaydedilebilir; OJT
                  taslağında aynı gün için yalnızca bir kayıt uygun sayılır.
                </Text>
              </View>
            ) : null}

            <Text style={styles.label}>Ek-16 İş Türü</Text>
""",
        "Tarih alanı uyarısı",
    )

    text = replace_once(
        text,
        "              Not: OJT taslağında aynı tarih yalnızca bir kez kullanılır. Aynı gün kaydedilmiş birden fazla iş arasından algoritmanın en uygun bulduğu tek kayıt seçilir. Uygulama tarih veya iş bilgisi üretmez; eksik kayıt bulunursa boş satır ve uyarı gösterir.\n",
        "              Not: Mükerrer güne yeni iş yazılabilir. OJT taslağında aynı tarih yalnızca bir kez kullanılır; aynı gün kaydedilmiş birden fazla iş arasından algoritmanın en uygun bulduğu tek kayıt seçilir. Diğer kayıtlar “Bu iş için uygun değil — aynı tarih kullanıldı” uyarısıyla gösterilir. Uygulama tarih veya iş bilgisi üretmez; eksik kayıt bulunursa boş satır ve uyarı gösterir.\n",
        "OJT açıklama notu",
    )

    text = replace_once(
        text,
        """  recordDescription: { color: colors.text, fontSize: 13, lineHeight: 19, marginTop: 7 },
  actionRow: { flexDirection: 'row', justifyContent: 'flex-end', gap: 8, marginTop: 12 },
""",
        """  recordDescription: { color: colors.text, fontSize: 13, lineHeight: 19, marginTop: 7 },
  duplicateDateNotice: { borderRadius: 9, padding: 10, marginTop: 10 },
  duplicateDateNoticeSelected: { backgroundColor: colors.successSoft },
  duplicateDateNoticeRejected: { backgroundColor: colors.dangerSoft },
  duplicateDateNoticeText: { fontSize: 12, fontWeight: '800', lineHeight: 17 },
  duplicateDateNoticeTextSelected: { color: colors.success },
  duplicateDateNoticeTextRejected: { color: colors.danger },
  duplicateDateFormWarning: { backgroundColor: colors.warningSoft, borderRadius: 9, padding: 10, marginTop: 8 },
  duplicateDateFormWarningText: { color: colors.warning, fontSize: 12, fontWeight: '700', lineHeight: 18 },
  actionRow: { flexDirection: 'row', justifyContent: 'flex-end', gap: 8, marginTop: 12 },
""",
        "Mükerrer tarih stilleri",
    )

    backup = target.with_suffix(".tsx.bak")
    shutil.copy2(target, backup)
    target.write_text(text, encoding="utf-8")

    print(f"Revizyon uygulandı: {target}")
    print(f"Yedek oluşturuldu: {backup}")
    print("Kontrol komutları:")
    print("  npx tsc --noEmit")
    print("  npm run lint")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
