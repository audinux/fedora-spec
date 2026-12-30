# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Batuque_BR.webp

Name: fm1-Batuque_BR
Version: 0.2
Release: 1%{?dist}
Summary: Brazilian rhythms for the FM-1: baião, xote, arrasta-pé, xaxado, coco, maracatu, frevo, piseiro and funk, each with intro, A and B variations, fill and ending. Play accordion or fife solos on the keys over the groove, or play the percussion itself. Every sound is synthesized.
License: GPL-3.0
URL: https://github.com/heronvitor/batuquebr
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/batuquebr-0.2.fwsc

%description
Brazilian rhythms for the FM-1: baião, xote, arrasta-pé, xaxado, coco, maracatu, frevo, piseiro and funk, each with intro, A and B variations, fill and ending. Play accordion or fife solos on the keys over the groove, or play the percussion itself. Every sound is synthesized.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.2-1
- update to Wed Dec 30 2026-1