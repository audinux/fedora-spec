# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Modular_Koi.webp

Name: fm1-Modular_Koi
Version: 0.1.3
Release: 1.beta%{?dist}
Summary: Modular Koi turns the FM-1 into a steel tongue drum played with your thumbs, held like a handheld console. Every note falls like a drop into a pond where koi swim; rain answers your phrases and night falls. A tape recorder keeps your sketches. Calm, made by a composer.
License: GPL-3.0
URL: https://github.com/bunglesociety/modular-koi
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/modularkoi-0.1.3-beta.fwsc

%description
Modular Koi turns the FM-1 into a steel tongue drum played with your thumbs, held like a handheld console. Every note falls like a drop into a pond where koi swim; rain answers your phrases and night falls. A tape recorder keeps your sketches. Calm, made by a composer.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.3-1.beta
- update to Wed Dec 30 2026-1