# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-InfeKt-FM1.webp

Name: fm1-InfeKt-FM1
Version: 1.32.2
Release: 1%{?dist}
Summary: Beta version. A virtual analog synthesizer: three oscillators per voice, two multimode filters, three LFOs, a modulation matrix, up to 16 voices and two parts. With effects, an arpeggiator, a sequencer and a drum machine. The factory sounds and wavetables are installed by its own installer page.
License: GPL-3.0
URL: https://github.com/j0kerpack/InfeKt-FM1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/infekt-1.32.2.fwsc

%description
Beta version. A virtual analog synthesizer: three oscillators per voice, two multimode filters, three LFOs, a modulation matrix, up to 16 voices and two parts. With effects, an arpeggiator, a sequencer and a drum machine. The factory sounds and wavetables are installed by its own installer page.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.32.2-1
- update to Wed Dec 30 2026-1